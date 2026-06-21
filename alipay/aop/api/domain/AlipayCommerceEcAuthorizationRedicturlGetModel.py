#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenAttributeDTO import OpenAttributeDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcAuthorizationRedicturlGetModel(AlipayModel):
    access_token: Optional[str] = None
    employee_id: Optional[str] = None
    enterprise_id: Optional[str] = None
    expense_type: Optional[str] = None
    expense_types: Optional[str] = None
    institution_id: Optional[str] = None
    menu_key: Optional[str] = None
    open_attribute_list: Optional[List[OpenAttributeDTO]] = None
    scene_type: Optional[str] = None
