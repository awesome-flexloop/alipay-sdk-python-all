#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LayerInfo(AlipayModel):
    layer_description: Optional[str] = None
    layer_display_name: Optional[str] = None
    layer_name: Optional[str] = None
    layer_version_description: Optional[str] = None
    layer_version_display_name: Optional[str] = None
    layer_version_image_display_names: Optional[str] = None
    layer_version_image_list: Optional[str] = None
    layer_version_name: Optional[str] = None
