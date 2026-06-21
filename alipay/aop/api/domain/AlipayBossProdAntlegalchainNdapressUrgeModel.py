#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlegalchainNdapressUrgeModel(AlipayModel):
    app_code: Optional[str] = None
    instl_id: Optional[str] = None
    opr_staff_id: Optional[str] = None
    staff_ids: Optional[str] = None
    tenant: Optional[str] = None
