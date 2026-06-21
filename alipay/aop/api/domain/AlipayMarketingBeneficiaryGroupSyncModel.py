#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingBeneficiaryGroupSyncModel(AlipayModel):
    action_type: Optional[str] = None
    bind_contact: Optional[str] = None
    channel: Optional[str] = None
    login_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    scene_code: Optional[str] = None
    turing_tag: Optional[str] = None
