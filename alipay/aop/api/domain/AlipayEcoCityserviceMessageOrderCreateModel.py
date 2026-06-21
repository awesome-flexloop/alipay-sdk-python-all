#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.MsgOrderExtInfo import MsgOrderExtInfo
from alipay.aop.api.domain.MsgOrderGoodsInfoList import MsgOrderGoodsInfoList
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCityserviceMessageOrderCreateModel(AlipayModel):
    app_code: Optional[str] = None
    certificate_number: Optional[str] = None
    city_code: Optional[str] = None
    encrypt_type: Optional[str] = None
    ext_info: Optional[MsgOrderExtInfo] = None
    goods_info_list: Optional[List[MsgOrderGoodsInfoList]] = None
    industry_id: Optional[str] = None
    mobile: Optional[str] = None
    open_id: Optional[str] = None
    order_amount: Optional[str] = None
    order_create_time: Optional[str] = None
    order_update_time: Optional[str] = None
    out_order_no: Optional[str] = None
    pay_amount: Optional[str] = None
    scene_type: Optional[str] = None
    status: Optional[str] = None
    target_url: Optional[str] = None
    template_id: Optional[str] = None
    user_id: Optional[str] = None
