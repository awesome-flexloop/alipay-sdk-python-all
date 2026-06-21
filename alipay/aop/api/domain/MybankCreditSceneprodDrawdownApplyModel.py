#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SceneProdPaymentAccountInfo import SceneProdPaymentAccountInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodDrawdownApplyModel(AlipayModel):
    customer_name: Optional[str] = None
    mybk_order_no: Optional[str] = None
    operate_type: Optional[str] = None
    out_order_no: Optional[str] = None
    out_param: Optional[str] = None
    out_seq_no: Optional[str] = None
    payment_detail_list: Optional[List[SceneProdPaymentAccountInfo]] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None
