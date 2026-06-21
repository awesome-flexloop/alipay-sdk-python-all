#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FxiaokeOperateLeadsMemberParams(AlipayModel):
    fxiaoke_leads_member_id: Optional[str] = None
    is_leader: Optional[str] = None
    leads_id: Optional[str] = None
    leads_member_id: Optional[str] = None
    member_role: Optional[str] = None
    member_work_no: Optional[str] = None
    work_no_create: Optional[str] = None
    work_no_update: Optional[str] = None
