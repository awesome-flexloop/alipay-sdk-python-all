#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KoubeiItemDescription import KoubeiItemDescription
from alipay.aop.api.domain.KoubeiOperationContext import KoubeiOperationContext
from alipay.aop.api.domain.KoubeiTradeVoucherItemTemplete import KoubeiTradeVoucherItemTemplete
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiItemCreateModel(AlipayModel):
    auth_code: Optional[str] = None
    category_id: Optional[str] = None
    cover: Optional[str] = None
    descriptions: Optional[List[KoubeiItemDescription]] = None
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    inventory: Optional[str] = None
    item_detail_url: Optional[str] = None
    item_type: Optional[str] = None
    memo: Optional[str] = None
    operation_context: Optional[KoubeiOperationContext] = None
    original_price: Optional[str] = None
    picture_details: Optional[str] = None
    price: Optional[str] = None
    price_mode: Optional[str] = None
    request_id: Optional[str] = None
    scene: Optional[str] = None
    shop_ids: Optional[str] = None
    subject: Optional[str] = None
    tb_cover: Optional[str] = None
    trade_voucher_item_template: Optional[KoubeiTradeVoucherItemTemplete] = None
    weight: Optional[str] = None
