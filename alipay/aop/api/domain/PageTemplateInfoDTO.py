#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PageTemplateParamInfoDTO import PageTemplateParamInfoDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PageTemplateInfoDTO(AlipayModel):
    code: Optional[str] = None
    creator_id: Optional[str] = None
    creator_name: Optional[str] = None
    current_version: Optional[str] = None
    edit_version: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_create_code: Optional[str] = None
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    modifier_id: Optional[str] = None
    modifier_name: Optional[str] = None
    name: Optional[str] = None
    param_template_list: Optional[List[PageTemplateParamInfoDTO]] = None
    picture_url: Optional[str] = None
    preview_url: Optional[str] = None
    resolve_code: Optional[str] = None
    run_version: Optional[str] = None
    type: Optional[str] = None
