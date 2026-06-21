#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCloudCloudbaseCouponsAlterQueryModel(AlipayModel):
    alter_spec_code: Optional[str] = None
    alter_type: Optional[str] = None
    biz_app_id: Optional[str] = None
    biz_env_id: Optional[str] = None
