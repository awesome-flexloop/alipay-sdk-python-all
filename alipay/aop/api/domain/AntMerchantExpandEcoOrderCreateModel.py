#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandEcoOrderCreateModel(AlipayModel):
    busi_platform: Optional[str] = None
    eco_code: Optional[str] = None
    express_no: Optional[str] = None
    order_status: Optional[str] = None
    order_time: Optional[str] = None
    out_order_id: Optional[str] = None
    product_image_file_keys: Optional[str] = None
    product_name: Optional[str] = None
    product_specifications: Optional[str] = None
    qrcode_imgs: Optional[str] = None
    qrcode_tokens: Optional[str] = None
    receive_time: Optional[str] = None
    send_time: Optional[str] = None
    shop_code: Optional[str] = None
    tag_ids: Optional[str] = None
