#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppItemAttrVO import AppItemAttrVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppLocalitemSpuSaveModel(AlipayModel):
    attrs: Optional[List[AppItemAttrVO]] = None
    category_id: Optional[str] = None
    item_type: Optional[str] = None
    out_spu_id: Optional[str] = None
    spu_id: Optional[str] = None
    spu_name: Optional[str] = None
    spu_status: Optional[str] = None
