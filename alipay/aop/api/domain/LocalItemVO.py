#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AppItemAttrVO import AppItemAttrVO
from alipay.aop.api.domain.LocalItemSkuQueryVO import LocalItemSkuQueryVO
from alipay.aop.api.domain.PhoneStructVO import PhoneStructVO
from alipay.aop.api.domain.TimeRangeStructVO import TimeRangeStructVO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class LocalItemVO(AlipayModel):
    attrs: Optional[AppItemAttrVO] = None
    category_id: Optional[str] = None
    customer_service_mobile: Optional[PhoneStructVO] = None
    head_img: Optional[str] = None
    item_details_page_model: Optional[str] = None
    item_id: Optional[str] = None
    item_type: Optional[str] = None
    merchant_name: Optional[str] = None
    out_item_id: Optional[str] = None
    path: Optional[str] = None
    skus: Optional[List[LocalItemSkuQueryVO]] = None
    sold_time: Optional[TimeRangeStructVO] = None
    spu_id: Optional[str] = None
    spu_status: Optional[str] = None
    stock_num: Optional[str] = None
    title: Optional[str] = None
