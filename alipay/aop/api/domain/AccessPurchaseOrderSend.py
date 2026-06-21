#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AccessPurchaseOrderSend(AlipayModel):
    asset_item_id: Optional[str] = None
    asset_order_id: Optional[str] = None
    asset_purchase_id: Optional[str] = None
    express_code: Optional[str] = None
    express_name: Optional[str] = None
    express_no: Optional[str] = None
    out_biz_no: Optional[str] = None
    po_no: Optional[str] = None
    return_qrcode_count: Optional[str] = None
    ship_count: Optional[str] = None
