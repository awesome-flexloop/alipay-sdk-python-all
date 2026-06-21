#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryOfflinelaborRegisterQueryModel(AlipayModel):
    application_status: Optional[str] = None
    job_id: Optional[str] = None
    job_name: Optional[str] = None
    out_regist_id: Optional[str] = None
    out_regist_no: Optional[str] = None
    out_register_id: Optional[str] = None
    out_register_no: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    project_id: Optional[str] = None
    project_name: Optional[str] = None
    reg_end_date: Optional[str] = None
    reg_start_date: Optional[str] = None
    user_name: Optional[str] = None
    user_phone_number: Optional[str] = None
