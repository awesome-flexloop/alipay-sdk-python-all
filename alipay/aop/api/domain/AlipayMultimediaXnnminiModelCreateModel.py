#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMultimediaXnnminiModelCreateModel(AlipayModel):
    biz_id: Optional[str] = None
    des: Optional[str] = None
    license: Optional[str] = None
    mini_app_id: Optional[str] = None
    name: Optional[str] = None
    open_id: Optional[str] = None
    ori_url: Optional[str] = None
    type: Optional[str] = None
    user_id: Optional[str] = None
    version_id: Optional[str] = None
