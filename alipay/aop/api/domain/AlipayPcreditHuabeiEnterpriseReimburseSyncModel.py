#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiEnterpriseReimburseSyncModel(AlipayModel):
    biz_reimburse_id: Optional[str] = None
    end_date: Optional[str] = None
    partner_id: Optional[str] = None
    start_date: Optional[str] = None
    status: Optional[str] = None
    title: Optional[str] = None
    user_id: Optional[str] = None
