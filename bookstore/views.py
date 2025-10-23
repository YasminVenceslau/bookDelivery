from django.http import HttpResponse
from django.template import loader
from django.views.decorators.csrf import csrf_exempt
import git


@csrf_exempt
def update(request):
    if request.method == "POST":
        """
        Faz o pull do repositório git hospedado no PythonAnywhere.
        Substitua o caminho abaixo pelo diretório do seu projeto.
        """
        repo = git.Repo('/home/BlackRosesS2/bookDelivery')  # ✅ caminho do seu projeto
        origin = repo.remotes.origin
        origin.pull()

        return HttpResponse("✅ Código atualizado no PythonAnywhere com sucesso!")
    else:
        return HttpResponse("❌ Método inválido. Use POST para atualizar o código.")


def hello_world(request):
    template = loader.get_template('hello_world.html')
    return HttpResponse(template.render())
