#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainSignIndexCreateModel(AlipayModel):
    app_name: Optional[str] = None
    biz_corp: Optional[str] = None
    biz_from: Optional[str] = None
    biz_scene: Optional[str] = None
    biz_unique_key: Optional[str] = None
    open_id: Optional[str] = None
    principal_id: Optional[str] = None
    principal_type: Optional[str] = None
    sign_version: Optional[str] = None
    tenant: Optional[str] = None
    valid_end_date: Optional[str] = None
    valid_start_date: Optional[str] = None
