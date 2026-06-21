(() => {
  let cartaoArrastado = null;

  document.querySelectorAll(".cartao[data-mover-url]").forEach((cartao) => {
    cartao.addEventListener("dragstart", () => {
      cartaoArrastado = cartao;
      cartao.classList.add("arrastando");
    });
    cartao.addEventListener("dragend", () => {
      cartao.classList.remove("arrastando");
      cartaoArrastado = null;
    });
  });

  document.querySelectorAll(".celula-quadro[data-destino-raia]").forEach((destino) => {
    destino.addEventListener("dragover", (evento) => {
      if (!cartaoArrastado) return;
      evento.preventDefault();
      destino.classList.add("destino-arraste");
    });
    destino.addEventListener("dragleave", () => {
      destino.classList.remove("destino-arraste");
    });
    destino.addEventListener("drop", async (evento) => {
      evento.preventDefault();
      destino.classList.remove("destino-arraste");
      if (!cartaoArrastado) return;

      const dados = new FormData();
      dados.set("raia_id", destino.dataset.destinoRaia);
      dados.set("coluna_id", destino.dataset.destinoColuna);
      try {
        const resposta = await fetch(cartaoArrastado.dataset.moverUrl, {
          method: "POST",
          body: dados,
          headers: {"X-Movimentacao-Arraste": "1"},
        });
        window.location.assign(resposta.url);
      } catch {
        window.location.reload();
      }
    });
  });
})();
