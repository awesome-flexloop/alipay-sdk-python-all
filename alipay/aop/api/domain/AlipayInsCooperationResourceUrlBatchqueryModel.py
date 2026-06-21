#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsCooperationResourceUrlBatchqueryModel(AlipayModel):
    action_time: Optional[str] = None
    app_name: Optional[str] = None
    app_token: Optional[str] = None
    biz_code: Optional[str] = None
    customer_id: Optional[str] = None
    item_id: Optional[str] = None
    item_type: Optional[str] = None
    operator_id: Optional[str] = None
    provider_code: Optional[str] = None
