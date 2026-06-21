#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperationResultExtInfo import OperationResultExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpIsvOperationSyncModel(AlipayModel):
    customer_type: Optional[str] = None
    ext_info: Optional[OperationResultExtInfo] = None
    implement_end_time: Optional[str] = None
    implement_object_name: Optional[str] = None
    implement_place: Optional[str] = None
    implement_result: Optional[str] = None
    implement_result_image: Optional[str] = None
    implement_result_remark: Optional[str] = None
    implement_start_time: Optional[str] = None
    item_code: Optional[str] = None
    item_price: Optional[str] = None
    merchant_pid: Optional[str] = None
    mini_appid: Optional[str] = None
    oppor_id: Optional[str] = None
    order_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    promotor_pid: Optional[str] = None
    shop_id: Optional[str] = None
    sub_promotor_pid: Optional[str] = None
