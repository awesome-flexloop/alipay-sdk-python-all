#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ItemRefundInfoVO import ItemRefundInfoVO
from alipay.aop.api.domain.ItemTagVO import ItemTagVO
from alipay.aop.api.domain.OrderCertificateInfoVO import OrderCertificateInfoVO
from alipay.aop.api.domain.RentItemInfoVO import RentItemInfoVO
from alipay.aop.api.domain.ShippingTimeLimitVO import ShippingTimeLimitVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderItemInfoVO(AlipayModel):
    bar_code: Optional[str] = None
    category_id: Optional[str] = None
    erp_code: Optional[str] = None
    head_img_url: Optional[str] = None
    item_brand: Optional[str] = None
    item_cnt: Optional[str] = None
    item_condition: Optional[str] = None
    item_condition_grade: Optional[str] = None
    item_id: Optional[str] = None
    item_name: Optional[str] = None
    item_refund_info: Optional[ItemRefundInfoVO] = None
    item_tags: Optional[ItemTagVO] = None
    order_certificate_infos: Optional[List[OrderCertificateInfoVO]] = None
    out_item_id: Optional[str] = None
    out_sku_id: Optional[str] = None
    rent_item_info: Optional[RentItemInfoVO] = None
    sale_price: Optional[str] = None
    shipping_time_limit: Optional[ShippingTimeLimitVO] = None
    sku_id: Optional[str] = None
