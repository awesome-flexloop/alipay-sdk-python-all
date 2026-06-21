#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppInvoiceInstitutionScopeModifyModel(AlipayModel):
    account_id: Optional[str] = None
    adapter_type: Optional[str] = None
    add_owner_id_list: Optional[str] = None
    add_owner_open_id_list: Optional[str] = None
    agreement_no: Optional[str] = None
    enterprise_id: Optional[str] = None
    institution_id: Optional[str] = None
    owner_type: Optional[str] = None
    remove_owner_id_list: Optional[str] = None
    remove_owner_open_id_list: Optional[str] = None
