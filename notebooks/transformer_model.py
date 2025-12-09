import torch
import torch.nn as nn


class TransformerRegressor(nn.Module):
    def __init__(self, seq_length, d_model=64, n_head=4, num_layers=2):
        """
        Transformer tabanlı zaman serisi regresyon modeli
        """

        super(TransformerRegressor, self).__init__()

        self.input_proj = nn.Linear(1, d_model)

        encoder_layer = nn.TransformerEncoderLayer(d_model, n_head, batch_first=True)

        self.transformer_encoder = nn.TransformerEncoder(encoder_layer, num_layers)

        self.fc_out = nn.Linear(d_model, 1)

    def forward(self, x):
        x = self.input_proj(x)
        x = self.transformer_encoder(x)
        last_time_step = x[:, -1, :]  # en son zaman adımı
        out = self.fc_out(last_time_step)

        return out
