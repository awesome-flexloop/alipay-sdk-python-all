#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiEnterpriseUserinfoSyncModel(AlipayModel):
    agreement_id: Optional[str] = None
    alipay_user_id: Optional[str] = None
    dept_name: Optional[str] = None
    employee_count: Optional[str] = None
    employee_level: Optional[str] = None
    employee_name: Optional[str] = None
    employee_position: Optional[str] = None
    entry_time: Optional[str] = None
    identity_no: Optional[str] = None
    mail_addr: Optional[str] = None
    management: Optional[str] = None
    mobile_no: Optional[str] = None
    partner_id: Optional[str] = None
