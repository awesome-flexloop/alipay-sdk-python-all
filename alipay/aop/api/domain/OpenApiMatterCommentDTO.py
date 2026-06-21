#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenApiMatterAttachmentDTO import OpenApiMatterAttachmentDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiMatterCommentDTO(AlipayModel):
    attachment_list: Optional[List[OpenApiMatterAttachmentDTO]] = None
    comment_code: Optional[str] = None
    content: Optional[str] = None
    gmt_create: Optional[str] = None
    matter_code: Optional[str] = None
    publisher_id: Optional[str] = None
    publisher_name: Optional[str] = None
    replied_comment_code: Optional[str] = None
    replied_content: Optional[str] = None
