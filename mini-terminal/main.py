import os
import click

@click.group()
def cli():
    """Mini Terminal"""

@cli.command() # 아래 함수를 명령어로 등록
def pwd(): # print working directory; 현재 디렉토리 위치 표시
    current = os.getcwd()
    click.echo(current) # current에 담겨있는 경로 출력

@cli.command()
def ls(): # list; 현재 디렉토리에 존재하는 파일 및 폴더 목록 표시
    files = os.listdir(os.getcwd())
    for file in files:
        click.echo(file)

@cli.command()  
@click.argument("name")
def mkdir(name): # create empty folder; 빈 폴더 생성
    os.mkdir(name)
    click.echo(f"Directory '{name}' created.")

@cli.command()
@click.argument("name")
def touch(name): # create empty file; 빈 파일 생성
    with open(name, "a"): # "w":write, "a":append, "r":read; w로 열면 기존 내용이 지워지기 때문에 기존 내용 보존을 위해 a 사용
        pass # 파일을 열기만 하고 추가 작업 없음


@cli.command()
@click.argument("name")
def cat(name): # 파일 내용 출력; concatenate
    with open(name, "r", encoding="utf-8") as f: # utf-8 사용으로 한글 글자 깨짐 방지
        content = f.read() # 내용 읽기
        click.echo(content) # print

@cli.command()
@click.argument("name")
def rm(name): # remove; 파일 삭제
    if click.confirm(f"'{name}' 파일을 삭제할까요?"):
        os.remove(name)
        click.echo(f"File '{name}' removed.")

if __name__ == "__main__":
    cli()