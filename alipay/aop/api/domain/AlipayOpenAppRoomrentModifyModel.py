#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppItemAttrVO import AppItemAttrVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppRoomrentModifyModel(AlipayModel):
    attrs: Optional[List[AppItemAttrVO]] = None
    category_id: Optional[str] = None
    head_img: Optional[str] = None
    out_item_id: Optional[str] = None
