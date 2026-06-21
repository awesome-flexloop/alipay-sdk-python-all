#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankCreditLoanapplyPromotionDynamicurlGetModel(AlipayModel):
    arrangement_no: Optional[str] = None
    biz_scene: Optional[str] = None
    dept_code: Optional[str] = None
    inst_staff_no: Optional[str] = None
    op_ch_code: Optional[str] = None
    passiver_cert_name: Optional[str] = None
    passiver_cert_no: Optional[str] = None
    passiver_id: Optional[str] = None
    recmd_inst_ip_id: Optional[str] = None
    recmd_inst_ip_role_id: Optional[str] = None
    staff_id: Optional[str] = None
    staff_type: Optional[str] = None
