#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EduSmActivityDTO(AlipayModel):
    activity_code: Optional[str] = None
    audit_date: Optional[str] = None
    audit_memo: Optional[str] = None
    biz_code: Optional[str] = None
    biz_id: Optional[str] = None
    gmt_create: Optional[str] = None
    isv_pid: Optional[str] = None
    sm_cn_name: Optional[str] = None
    sm_id: Optional[str] = None
    sm_level: Optional[str] = None
    sm_mcc: Optional[str] = None
    sm_mcc_name: Optional[str] = None
    sm_new_mcc: Optional[str] = None
    sm_new_mcc_name: Optional[str] = None
    status: Optional[str] = None
