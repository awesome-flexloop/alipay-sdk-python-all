#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.KeyValueMap import KeyValueMap
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BenefitGoodDetail(AlipayModel):
    alipay_product_id: Optional[str] = None
    category_id: Optional[str] = None
    category_name: Optional[str] = None
    detail_url: Optional[str] = None
    expiration_date: Optional[str] = None
    ext_info: Optional[List[KeyValueMap]] = None
    last_modified: Optional[str] = None
    main_image: Optional[str] = None
    original_price: Optional[str] = None
    out_product_id: Optional[str] = None
    out_product_status: Optional[str] = None
    pid: Optional[str] = None
    prescription_drug: Optional[str] = None
    product_brand: Optional[str] = None
    product_code: Optional[str] = None
    product_desc: Optional[str] = None
    product_feature: Optional[str] = None
    product_name: Optional[str] = None
    product_origin: Optional[str] = None
    product_spec: Optional[str] = None
    product_type: Optional[str] = None
    shop_id: Optional[str] = None
    source_channel: Optional[str] = None
    sub_images: Optional[str] = None
    sub_title: Optional[str] = None
    suitable_crowd: Optional[str] = None
