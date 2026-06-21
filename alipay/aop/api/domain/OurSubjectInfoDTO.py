#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AlcollectioncenterUserDTO import AlcollectioncenterUserDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OurSubjectInfoDTO(AlipayModel):
    bank_code: Optional[str] = None
    deposit_bank: Optional[str] = None
    entity_id: Optional[str] = None
    operator: Optional[AlcollectioncenterUserDTO] = None
    ou_code: Optional[str] = None
    our_bank_account: Optional[str] = None
    our_biz_bu: Optional[str] = None
    our_biz_principal: Optional[AlcollectioncenterUserDTO] = None
    our_contact_email: Optional[str] = None
    our_contact_name: Optional[str] = None
    our_contact_no: Optional[str] = None
    our_contact_phone: Optional[str] = None
    our_finance_principal: Optional[AlcollectioncenterUserDTO] = None
    our_middle_ground_principal: Optional[AlcollectioncenterUserDTO] = None
    our_payee_account_name: Optional[str] = None
    our_settle_principal: Optional[AlcollectioncenterUserDTO] = None
    our_subject: Optional[str] = None
    our_subject_id: Optional[str] = None
