#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OBContractDTO import OBContractDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OBCompanyDTO(AlipayModel):
    cert_no: Optional[str] = None
    contract_list: Optional[List[OBContractDTO]] = None
    entity_id: Optional[str] = None
    entity_name: Optional[str] = None
    ma_check_status: Optional[str] = None
    org_id: Optional[str] = None
    work_order_permission: Optional[str] = None
