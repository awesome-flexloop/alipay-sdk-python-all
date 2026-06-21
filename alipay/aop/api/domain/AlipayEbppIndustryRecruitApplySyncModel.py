#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryRecruitApplySyncModel(AlipayModel):
    apply_change_time: Optional[str] = None
    apply_open_id: Optional[str] = None
    apply_status: Optional[str] = None
    apply_time: Optional[str] = None
    apply_user_id: Optional[str] = None
    biz_id: Optional[str] = None
    client_apply_url: Optional[str] = None
    inappropriate_reason: Optional[str] = None
    inter_address: Optional[str] = None
    inter_time: Optional[str] = None
    iot_sn: Optional[str] = None
    out_apply_id: Optional[str] = None
    out_job_id: Optional[str] = None
    out_user_id: Optional[str] = None
    server_apply_url: Optional[str] = None
    source: Optional[str] = None
