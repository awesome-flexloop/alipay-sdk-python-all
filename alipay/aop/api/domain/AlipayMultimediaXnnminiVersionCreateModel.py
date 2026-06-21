#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMultimediaXnnminiVersionCreateModel(AlipayModel):
    biz_id: Optional[str] = None
    des: Optional[str] = None
    mini_app_id: Optional[str] = None
    model_version: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
