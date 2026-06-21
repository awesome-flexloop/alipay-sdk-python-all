#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.GroupSetting import GroupSetting
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipaySocialBaseGroupCreateModel(AlipayModel):
    biz_no: Optional[str] = None
    biz_type: Optional[str] = None
    group_settings: Optional[GroupSetting] = None
    master_id: Optional[str] = None
