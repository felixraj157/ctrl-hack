import torch
import timm

MODEL_PATH = "models/deepfake_model.pth"

def load_model():

    model = timm.create_model("efficientnet_b4", pretrained=False)

    model.classifier = torch.nn.Linear(model.classifier.in_features, 1)

    checkpoint = torch.load(MODEL_PATH, map_location="cpu")

    model.load_state_dict(checkpoint)

    model.eval()

    return model