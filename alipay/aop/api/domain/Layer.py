#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.LayerVersion import LayerVersion
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class Layer(AlipayModel):
    description: Optional[str] = None
    display_name: Optional[str] = None
    gmt_modified: Optional[str] = None
    latest_layer_version_name: Optional[str] = None
    layer_name: Optional[str] = None
    layer_version: Optional[LayerVersion] = None
