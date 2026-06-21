#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrgLoanDetail import OrgLoanDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistCarfinApplystatusencryptNotifyModel(AlipayModel):
    apply_no: Optional[str] = None
    loan_list: Optional[List[OrgLoanDetail]] = None
    org_status: Optional[str] = None
    out_apply_no: Optional[str] = None
    status: Optional[str] = None
