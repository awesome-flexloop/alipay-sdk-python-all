#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.KnxAuthDetail import KnxAuthDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalArchiveEmpowerSaveModel(AlipayModel):
    access_token: Optional[str] = None
    auth_action: Optional[str] = None
    auth_code: Optional[str] = None
    auth_status: Optional[str] = None
    data_source: Optional[str] = None
    knx_auth_datail: Optional[KnxAuthDetail] = None
    member_id: Optional[str] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
