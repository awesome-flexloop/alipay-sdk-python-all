#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EnterpriseProfilesDTO(AlipayModel):
    access_channel: Optional[str] = None
    create_iot_group: Optional[str] = None
    credit_applicant_mobile: Optional[str] = None
    fund_biz_scene: Optional[str] = None
    group_app_id: Optional[str] = None
    pc_invite_url_mode: Optional[str] = None
