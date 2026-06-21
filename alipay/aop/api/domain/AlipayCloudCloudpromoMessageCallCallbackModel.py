#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CallBackActionDetail import CallBackActionDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudpromoMessageCallCallbackModel(AlipayModel):
    action_detail: Optional[CallBackActionDetail] = None
    action_result: Optional[str] = None
    biz_id: Optional[str] = None
    call_times: Optional[str] = None
    customer_key: Optional[str] = None
    out_serial_no: Optional[str] = None
    param_type: Optional[str] = None
    result_code: Optional[str] = None
    result_msg: Optional[str] = None
    scene_strategy_id: Optional[str] = None
