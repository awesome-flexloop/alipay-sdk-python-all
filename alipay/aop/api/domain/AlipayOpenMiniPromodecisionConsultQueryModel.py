#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ItemDetailInfo import ItemDetailInfo
from alipay.aop.api.domain.OutPromoInfo import OutPromoInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniPromodecisionConsultQueryModel(AlipayModel):
    item_detail_info: Optional[ItemDetailInfo] = None
    open_id: Optional[str] = None
    out_promo_info: Optional[OutPromoInfo] = None
    user_id: Optional[str] = None
