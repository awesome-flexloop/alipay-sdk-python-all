#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ContentExtensionForOpenapi import ContentExtensionForOpenapi
from alipay.aop.api.domain.ContentObjectRelationForOpenapi import ContentObjectRelationForOpenapi
from alipay.aop.api.domain.LabelForOpenapi import LabelForOpenapi
from alipay.aop.api.domain.PrincipalForOpenapi import PrincipalForOpenapi
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiContentContentinfoModifyModel(AlipayModel):
    action_url: Optional[str] = None
    author: Optional[PrincipalForOpenapi] = None
    biz_type: Optional[str] = None
    content_desc: Optional[str] = None
    content_id: Optional[str] = None
    content_object_relation_list: Optional[List[ContentObjectRelationForOpenapi]] = None
    content_type: Optional[str] = None
    cover_pics: Optional[str] = None
    ext_info: Optional[str] = None
    extensions: Optional[List[ContentExtensionForOpenapi]] = None
    external_id: Optional[str] = None
    label_list: Optional[List[LabelForOpenapi]] = None
    request_token: Optional[str] = None
    status: Optional[str] = None
    sub_title: Optional[str] = None
    title: Optional[str] = None
