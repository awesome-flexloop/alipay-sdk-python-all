#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IdentityDTO import IdentityDTO
from alipay.aop.api.domain.LocationDTO import LocationDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlegalchainFilenotaryCreateModel(AlipayModel):
    app_code: Optional[str] = None
    business_line_code: Optional[str] = None
    business_unique_id: Optional[str] = None
    customer: Optional[IdentityDTO] = None
    entity: Optional[IdentityDTO] = None
    file_id: Optional[str] = None
    location: Optional[LocationDTO] = None
    scene_code: Optional[str] = None
    submitter_name: Optional[str] = None
    submitter_uid: Optional[str] = None
    tenant: Optional[str] = None
    token_key: Optional[str] = None
