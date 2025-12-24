
# memory/__init__.py
from transformers import AutoTokenizer, AutoModel
from torch import Tensor
from torch.nn import functional as F

from somebot.logger import logger

logger.info("Loading internal AI memory module.")
tokenizer = AutoTokenizer.from_pretrained('intfloat/e5-base-v2')
model = AutoModel.from_pretrained('intfloat/e5-base-v2')

def embed(texts: list[str]) -> Tensor:
    # prepare batch
    batch_dict = tokenizer(texts, max_length=512, padding=True, truncation=True, return_tensors='pt')
    # infer
    outputs = model(**batch_dict)
    # post process tensors
    last_hidden_states = outputs.last_hidden_state
    attention_mask = batch_dict['attention_mask']
    last_hidden = last_hidden_states.masked_fill(~attention_mask[..., None].bool(), 0.0)
    embeddings = last_hidden.sum(dim=1) / attention_mask.sum(dim=1)[..., None]
    # normalize
    return F.normalize(embeddings, p=2, dim=1)