#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IdTypeUserDetail import IdTypeUserDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenAppIdtypetestallOpenidbizmockQueryModel(AlipayModel):
    id_type: Optional[str] = None
    id_type_list: Optional[str] = None
    list_id_type: Optional[str] = None
    list_open_id: Optional[str] = None
    list_user_id: Optional[str] = None
    open_id: Optional[str] = None
    open_id_list: Optional[str] = None
    user_detail: Optional[IdTypeUserDetail] = None
    user_detail_list: Optional[List[IdTypeUserDetail]] = None
    user_id: Optional[str] = None
    user_id_list: Optional[str] = None
