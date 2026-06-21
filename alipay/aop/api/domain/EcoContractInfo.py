#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcoContractDetailInfo import EcoContractDetailInfo
from alipay.aop.api.domain.EcoContractParticipantInfo import EcoContractParticipantInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcoContractInfo(AlipayModel):
    contract_end_time: Optional[str] = None
    contract_start_time: Optional[str] = None
    detail_info: Optional[EcoContractDetailInfo] = None
    name: Optional[str] = None
    out_contract_id: Optional[str] = None
    participant: Optional[List[EcoContractParticipantInfo]] = None
    sign_deadline_time: Optional[str] = None
    sign_end_time: Optional[str] = None
    sign_start_time: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
