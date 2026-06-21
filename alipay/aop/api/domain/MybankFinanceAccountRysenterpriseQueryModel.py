#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MybankFinanceAccountRysenterpriseQueryModel(AlipayModel):
    account_no: Optional[str] = None
    ip_id: Optional[str] = None
    ip_role_id: Optional[str] = None
    out_channel_id: Optional[str] = None
    out_channel_type: Optional[str] = None
    scene_code: Optional[str] = None
    tnt_inst_id: Optional[str] = None
