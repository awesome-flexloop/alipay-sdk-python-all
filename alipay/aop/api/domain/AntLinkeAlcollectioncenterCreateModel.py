#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AlCollectionCreateDebtDTO import AlCollectionCreateDebtDTO
from alipay.aop.api.domain.AlCollectionReceiveBaseInfoDTO import AlCollectionReceiveBaseInfoDTO
from alipay.aop.api.domain.ContractInfoDTO import ContractInfoDTO
from alipay.aop.api.domain.OppositeSubjectDTO import OppositeSubjectDTO
from alipay.aop.api.domain.OurSubjectInfoDTO import OurSubjectInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntLinkeAlcollectioncenterCreateModel(AlipayModel):
    al_collection_create_debt: Optional[AlCollectionCreateDebtDTO] = None
    app_name: Optional[str] = None
    base_info: Optional[AlCollectionReceiveBaseInfoDTO] = None
    contract_info: Optional[ContractInfoDTO] = None
    operator: Optional[str] = None
    opposite_subject_dto: Optional[OppositeSubjectDTO] = None
    our_subject_info: Optional[OurSubjectInfoDTO] = None
    tenant: Optional[str] = None
