#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcProtocolInfo import EcProtocolInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class EcContractInfo(AlipayModel):
    cancel_time: Optional[str] = None
    contract_id: Optional[str] = None
    contract_title: Optional[str] = None
    first_party_id: Optional[str] = None
    first_party_name: Optional[str] = None
    out_request_no: Optional[str] = None
    protocol_info_list: Optional[List[EcProtocolInfo]] = None
    scene: Optional[str] = None
    second_party_id: Optional[str] = None
    second_party_name: Optional[str] = None
    sign_time: Optional[str] = None
    status: Optional[str] = None
