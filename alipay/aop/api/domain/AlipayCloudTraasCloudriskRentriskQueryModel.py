#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.RentCustomerDetail import RentCustomerDetail
from alipay.aop.api.domain.RentDeliveryDetail import RentDeliveryDetail
from alipay.aop.api.domain.RentItemDetail import RentItemDetail
from alipay.aop.api.domain.RentPriceDetail import RentPriceDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudTraasCloudriskRentriskQueryModel(AlipayModel):
    cert_no: Optional[str] = None
    customer_detail: Optional[RentCustomerDetail] = None
    customer_id: Optional[str] = None
    customer_open_id: Optional[str] = None
    customer_type: Optional[str] = None
    delivery_detail: Optional[RentDeliveryDetail] = None
    item_detail: Optional[RentItemDetail] = None
    mobile: Optional[str] = None
    out_biz_no: Optional[str] = None
    price_detail: Optional[RentPriceDetail] = None
    risk_biz_scene: Optional[str] = None
    source: Optional[str] = None
    user_authorization: Optional[str] = None
