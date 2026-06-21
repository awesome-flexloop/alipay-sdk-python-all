#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.BrandFileInfoOpenApi import BrandFileInfoOpenApi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class BrandAuthMaterialInfoOpenApi(AlipayModel):
    auth_level: Optional[str] = None
    belong_person: Optional[str] = None
    brand_manage_type: Optional[str] = None
    brand_relation_proof: Optional[List[BrandFileInfoOpenApi]] = None
    id_card_file: Optional[List[BrandFileInfoOpenApi]] = None
    passport: Optional[List[BrandFileInfoOpenApi]] = None
    person_certification: Optional[str] = None
    qualifications: Optional[List[BrandFileInfoOpenApi]] = None
