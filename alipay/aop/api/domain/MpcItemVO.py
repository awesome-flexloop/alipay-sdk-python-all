#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MpcSkuVO import MpcSkuVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MpcItemVO(AlipayModel):
    category_id: Optional[str] = None
    detail_page_model: Optional[str] = None
    img_url: Optional[str] = None
    main_pic: Optional[str] = None
    mpc_item_id: Optional[str] = None
    mpc_sku_vo: Optional[List[MpcSkuVO]] = None
    out_item_id: Optional[str] = None
    path: Optional[str] = None
    price: Optional[str] = None
    title: Optional[str] = None
