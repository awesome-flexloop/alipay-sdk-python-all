#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryRecruitSettlementSyncModel(AlipayModel):
    attendance_time: Optional[str] = None
    client_settlement_url: Optional[str] = None
    job_salary: Optional[str] = None
    job_salary_type: Optional[str] = None
    out_apply_id: Optional[str] = None
    out_attendance_ids: Optional[str] = None
    out_job_id: Optional[str] = None
    out_settlement_id: Optional[str] = None
    out_user_id: Optional[str] = None
    real_attendance_time: Optional[str] = None
    real_settle_amount: Optional[str] = None
    server_settlement_url: Optional[str] = None
    settle_amount: Optional[str] = None
    settle_status: Optional[str] = None
    source: Optional[str] = None
