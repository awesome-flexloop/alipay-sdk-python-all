#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AmountTypeData import AmountTypeData
from alipay.aop.api.domain.TaskTypeData import TaskTypeData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCreditPeZmgoCumulationSyncModel(AlipayModel):
    agreement_no: Optional[str] = None
    amount_type_data: Optional[AmountTypeData] = None
    biz_action: Optional[str] = None
    biz_time: Optional[str] = None
    cumulate_data_type: Optional[str] = None
    ext_info: Optional[str] = None
    has_alipay_trade: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    partner_id: Optional[str] = None
    pay_out_biz_no: Optional[str] = None
    request_from: Optional[str] = None
    task_type_data: Optional[TaskTypeData] = None
    user_id: Optional[str] = None
