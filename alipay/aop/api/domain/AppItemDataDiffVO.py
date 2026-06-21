#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppItemSkuDiffVO import AppItemSkuDiffVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppItemDataDiffVO(AlipayModel):
    head_img: Optional[str] = None
    image_list: Optional[str] = None
    sale_status: Optional[str] = None
    skus: Optional[List[AppItemSkuDiffVO]] = None
    title: Optional[str] = None
