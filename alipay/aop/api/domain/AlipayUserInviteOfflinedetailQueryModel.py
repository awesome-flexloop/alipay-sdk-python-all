#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserInviteOfflinedetailQueryModel(AlipayModel):
    page: Optional[str] = None
    page_size: Optional[str] = None
    partner_id: Optional[str] = None
    pid: Optional[str] = None
    report_date: Optional[str] = None
    task_id: Optional[str] = None
