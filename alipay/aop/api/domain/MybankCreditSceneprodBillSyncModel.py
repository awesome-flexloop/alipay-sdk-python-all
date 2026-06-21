#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SceneProdBillDetail import SceneProdBillDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditSceneprodBillSyncModel(AlipayModel):
    app_seq_no: Optional[str] = None
    bill_list: Optional[List[SceneProdBillDetail]] = None
    cert_name: Optional[str] = None
    cert_no: Optional[str] = None
    drawdown_no: Optional[str] = None
    ext_param: Optional[str] = None
    org_code: Optional[str] = None
    out_order_no: Optional[str] = None
    product_code: Optional[str] = None
    site: Optional[str] = None
    site_user_id: Optional[str] = None
