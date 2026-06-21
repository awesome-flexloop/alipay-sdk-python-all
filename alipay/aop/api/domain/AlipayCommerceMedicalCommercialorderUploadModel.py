#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MedicalCommercialOrderUploadExtInfo import MedicalCommercialOrderUploadExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalCommercialorderUploadModel(AlipayModel):
    actual_amount: Optional[str] = None
    alipay_trade_no: Optional[str] = None
    buyer_open_id: Optional[str] = None
    buyer_uid: Optional[str] = None
    ext_info: Optional[MedicalCommercialOrderUploadExtInfo] = None
    goods_app_code: Optional[str] = None
    goods_desc: Optional[str] = None
    goods_name: Optional[str] = None
    merchant_order_detail_url: Optional[str] = None
    order_amount: Optional[str] = None
    order_create_time: Optional[str] = None
    order_modified_time: Optional[str] = None
    order_status: Optional[str] = None
    order_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_biz_type: Optional[str] = None
    out_goods_id: Optional[str] = None
