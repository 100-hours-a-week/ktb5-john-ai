import os
import click

@click.group()
def cli():
    """Mini Terminal"""

def fail(command, name, error): # traceback 대신 한 줄 에러 메시지를 출력하고 종료 코드 1로 종료
    raise click.ClickException(f"{command}: {name}: {error.strerror}")

@cli.command() # 아래 함수를 명령어로 등록
def pwd(): # print working directory
    """현재 디렉토리 위치 표시"""
    current = os.getcwd()
    click.echo(current) # current에 담겨있는 경로 출력

@cli.command()
@click.argument("path", default=".", type=click.Path(exists=True, file_okay=False)) # 생략하면 현재 디렉토리
@click.option("-a", "--all", "show_all", is_flag=True, help="숨김 파일도 표시")
def ls(path, show_all): # list
    """디렉토리에 존재하는 파일 및 폴더 목록 표시"""
    try:
        files = sorted(os.listdir(path)) # listdir은 순서를 보장하지 않으므로 정렬
    except OSError as e:
        fail("ls", path, e)
    for file in files:
        if show_all or not file.startswith("."):
            click.echo(file)

@cli.command()
@click.argument("name")
def mkdir(name): # make directory
    """빈 폴더 생성"""
    try:
        os.mkdir(name)
    except OSError as e:
        fail("mkdir", name, e)
    click.echo(f"'{name}' 폴더를 생성했습니다.")

@cli.command()
@click.argument("name")
def touch(name):
    """빈 파일 생성 (이미 있으면 수정 시간만 갱신)"""
    try:
        with open(name, "a"): # "w":write, "a":append, "r":read; w로 열면 기존 내용이 지워지기 때문에 기존 내용 보존을 위해 a 사용
            os.utime(name) # 수정 시간을 현재 시간으로 갱신
    except OSError as e:
        fail("touch", name, e)

@cli.command()
@click.argument("name", type=click.Path(exists=True, dir_okay=False)) # 존재하는 파일만 허용
def cat(name): # concatenate
    """파일 내용 출력"""
    try:
        with open(name, "r", encoding="utf-8") as f: # utf-8 사용으로 한글 글자 깨짐 방지
            content = f.read() # 내용 읽기
    except UnicodeDecodeError: # OSError가 아니므로 따로 처리
        raise click.ClickException(f"cat: {name}: UTF-8 텍스트 파일이 아닙니다.")
    except OSError as e:
        fail("cat", name, e)
    click.echo(content, nl=False) # 파일 내용 그대로 출력 (줄바꿈 추가 안 함)

@cli.command()
@click.argument("name", type=click.Path(exists=True, dir_okay=False)) # 삭제 여부를 묻기 전에 파일 존재 확인
def rm(name): # remove
    """파일 삭제"""
    if click.confirm(f"'{name}' 파일을 삭제할까요?"):
        try:
            os.remove(name)
        except OSError as e:
            fail("rm", name, e)
        click.echo(f"'{name}' 파일을 삭제했습니다.")

if __name__ == "__main__":
    cli()
