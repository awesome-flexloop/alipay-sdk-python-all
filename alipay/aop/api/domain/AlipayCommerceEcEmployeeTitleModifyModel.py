#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.EcEmployeeTitleModifyTaxNoAndTitleId import EcEmployeeTitleModifyTaxNoAndTitleId
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcEmployeeTitleModifyModel(AlipayModel):
    account_id: Optional[str] = None
    create_by: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    modify_by: Optional[str] = None
    multi_title_list: Optional[List[EcEmployeeTitleModifyTaxNoAndTitleId]] = None
    new_title_id: Optional[str] = None
    old_title_id: Optional[str] = None
    open_id: Optional[str] = None
    tax_register_no: Optional[str] = None
    title_tag: Optional[str] = None
    user_id: Optional[str] = None
