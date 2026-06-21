#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlegalchainNdalistQueryModel(AlipayModel):
    app_code: Optional[str] = None
    instl_id: Optional[str] = None
    opr_staff_id: Optional[str] = None
    page: Optional[str] = None
    sign_status: Optional[str] = None
    size: Optional[str] = None
    staff_id: Optional[str] = None
    staff_name: Optional[str] = None
    tenant: Optional[str] = None
