#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryRecruitMessageSendModel(AlipayModel):
    notify_type: Optional[str] = None
    out_apply_id_list: Optional[str] = None
    out_job_id: Optional[str] = None
    server_job_url: Optional[str] = None
    surplus_time: Optional[str] = None
