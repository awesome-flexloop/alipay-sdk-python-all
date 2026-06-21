#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LayerVersion(AlipayModel):
    description: Optional[str] = None
    display_name: Optional[str] = None
    enable_delete: Optional[str] = None
    gmt_create: Optional[str] = None
    image_display_names: Optional[str] = None
    image_list: Optional[str] = None
    layer_name: Optional[str] = None
    layer_version_name: Optional[str] = None
