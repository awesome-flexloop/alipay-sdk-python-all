#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LayerBinding(AlipayModel):
    layer_name: Optional[str] = None
    layer_version_name: Optional[str] = None
    sort_score: Optional[str] = None
