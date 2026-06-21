#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CarfinSignInfo import CarfinSignInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AgreementFullInfo(AlipayModel):
    agreement_no: Optional[str] = None
    agreement_version: Optional[str] = None
    content: Optional[str] = None
    contract_no: Optional[str] = None
    file_id: Optional[str] = None
    sign_info_list: Optional[List[CarfinSignInfo]] = None
    sign_status: Optional[str] = None
    sign_time: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
