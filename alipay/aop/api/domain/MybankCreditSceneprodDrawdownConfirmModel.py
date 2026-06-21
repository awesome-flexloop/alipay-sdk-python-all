#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SceneDrawdownDetail import SceneDrawdownDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodDrawdownConfirmModel(AlipayModel):
    apply_no: Optional[str] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    drawdown_list: Optional[List[SceneDrawdownDetail]] = None
    error_msg: Optional[str] = None
    fin_order_no: Optional[str] = None
    process_result: Optional[str] = None
    remark: Optional[str] = None
    request_id: Optional[str] = None
