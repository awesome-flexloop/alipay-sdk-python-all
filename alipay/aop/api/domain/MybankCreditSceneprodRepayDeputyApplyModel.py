#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SceneProdDeputyPaymentBillDetail import SceneProdDeputyPaymentBillDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodRepayDeputyApplyModel(AlipayModel):
    app_seqno: Optional[str] = None
    bill_list: Optional[List[SceneProdDeputyPaymentBillDetail]] = None
    drawdown_no: Optional[str] = None
    operation_type: Optional[str] = None
    org_code: Optional[str] = None
    product_code: Optional[str] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None
